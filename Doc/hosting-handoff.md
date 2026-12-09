# Hand-off: hosting the "Christianity" app back-end for free

Paste this whole note into the Claude in Chrome chat so it knows the plan. Last updated: 5 December 2026.

## The app

- A Christian app for Cambodia, in English and Khmer. Android only for now (package `com.christianity.prumny`).
- **Front-end:** Flutter.
- **Back-end:** Laravel 12 with a MariaDB 11.4 database and an admin panel. It runs in Docker Compose on my Mac with four services:
  - `app`: the web server, on port 8000, mapped to 80 inside.
  - `db`: MariaDB.
  - `queue`: background jobs.
  - `scheduler`: timed tasks.

  There is also a `pot-provider` service that is no longer needed. Leave it out on the server.
- **What it does:**
  - embeds YouTube videos by link (no downloads, no audio uploads);
  - offers Sabbath School books as PDFs;
  - shows a daily Bible verse (a year of verses is already loaded; it changes at midnight with no cron job);
  - shows youth activity posts;
  - sends push notifications through Firebase Cloud Messaging. These go out right after an admin publishes something; no cron job is needed.
- **Uploaded files:** the PDFs and images are stored on disk, in a Docker volume called `eradio_storage`.

## Where the code is

- GitHub account **`prumny-adventist`**. Both repos are **private**:
  - `prumny-adventist/christian_back_end`, branch **`christian-app`** (the server runs this one).
  - `prumny-adventist/christian_front_end`, branch **`christian-app`** (the phone app; not needed on the server).
- The newest work is on `christian-app`. `main` is older, and I may merge pull requests into it later.
- **Not on GitHub on purpose.** These are copied from my Mac to the server only by SSH (scp), never through a website:
  - `christian_back_end/.env`: settings and passwords. Its `APP_KEY` must stay the same on the server, or saved encrypted settings can't be read.
  - `christian_back_end/secrets/firebase-key.json`: the Firebase service-account key. **Never paste it into a web page, chat or form.**
  - The database contents and the uploaded PDFs and images.

## The hosting plan

I chose **Oracle Cloud Always Free**:

- **Server:** Ubuntu, "Ampere A1" shape, 2 OCPUs and 12 GB of memory. That is the whole free allowance (mid-2026 limits).
- **Region:** Singapore, the closest to Cambodia. The home region can't be changed later.
- **Disk:** 200 GB in total for the account. The boot disk counts toward it.
- **Traffic:** 10 TB a month of outgoing traffic.

**Known risks:**

- Sign-ups are sometimes rejected, and Oracle sometimes reports "out of capacity" when creating a server, so it may take several tries.
- Free servers that stay almost completely idle for 7 days can be reclaimed.
- Oracle can change the free limits.
- There's no backup guarantee, so nightly backups will also be kept off the server.

If Oracle doesn't work out, the fallback is a $4–6 a month server in Singapore (Hetzner, DigitalOcean or Vultr). The steps are the same.

## What I need help with in the browser (Claude in Chrome)

Please guide me step by step. Stop and ask me before anything that costs money, upgrades an account, changes who can see a repo, or deletes something other than step 0.

0. **First: delete an exposed GitHub token.** Sign in to GitHub as `prumny-adventist` → Settings → Developer settings → Personal access tokens → Tokens (classic). Delete the token I pasted into a chat on 5 December 2026; it starts with `ghp_Kt1w`. It has full access to the account. Do this before anything else.
1. **Sign up** at oracle.com/cloud/free with home region **Singapore**. The card is for identity checks only. **Do not** upgrade to Pay As You Go without asking me.
2. **Create the server.** Go to Compute → Instances → Create:
   - Name: e.g. `christianity`.
   - Image: Ubuntu 24.04 (the aarch64 / Arm build).
   - Shape: Ampere `VM.Standard.A1.Flex`, 2 OCPUs, 12 GB.
   - Boot disk: about 100 GB, which stays inside the free 200 GB.
   - A public IPv4 address.
   - Make sure the console shows the "Always Free eligible" label before creating it.
   - If it says "out of capacity", try another availability domain or try again later.
3. **SSH key.** Let Oracle generate the key pair and download the private key. I'll move it on my Mac to `~/.ssh/oracle-christianity.key`. The private key must not be pasted anywhere online.
4. **Open the web ports in Oracle.** In the instance's subnet → Security List → Ingress rules, add TCP **80** and **443** from `0.0.0.0/0`. Port 22 for SSH is usually open already.

   The Ubuntu firewall inside the server also blocks 80 and 443 by default. Claude Code will open those when it sets up the server; that part isn't done in the browser.
5. **Free web address.** Sign in at duckdns.org, for example with GitHub. Create a subdomain (for example `christianity-app.duckdns.org`) and point it to the server's public IP. If I buy my own domain instead, set an A record to the IP.
6. **Read-only access to the code for the server (deploy key).** Wait until Claude Code has made a key on the server and given me its **public** key; it is one line starting with `ssh-ed25519`. Then go to GitHub → `prumny-adventist/christian_back_end` → Settings → Deploy keys → Add deploy key. Paste the public key, name it `oracle-server`, and leave **"Allow write access" unchecked**.
7. **Write down** the public IP, the username (`ubuntu`), the domain and where the SSH key is saved, so I can give them to Claude Code.

## What Claude Code (in VS Code) will do afterwards

Claude Code works in my project folder and can use SSH; the browser extension can't. Once the server exists, I'll give Claude Code the IP, the domain and the SSH key path. It will then:

- prepare the server: updates, Docker, swap, and open ports 80 and 443 in the Ubuntu firewall;
- make a read-only deploy key on the server, and download the `christian-app` branch from GitHub with it (step 6 above);
- make a production Docker setup: HTTPS through Caddy with a free Let's Encrypt certificate, no `pot-provider`, `APP_ENV=production`, `APP_DEBUG=false`, and `APP_URL=https://<domain>`;
- copy `.env`, the Firebase key, the database and the uploaded files from my Mac over SSH, then start everything and check it;
- add nightly database backups, with a copy kept off the server;
- point the phone app at the new `https://` address, build the release APK, and push the changes to GitHub.

## Notes

- After the move: admin panel at `https://<domain>/login`, API at `https://<domain>/api`.
- `FIREBASE_CREDENTIALS` stays `/var/www/html/secrets/firebase-key.json` on the server.
- Two test books ("Spectrum Math K (test)" and "Spectrum Spelling 3 (test)") are in Sabbath School. They are copyrighted workbooks and must be deleted before the app goes public.
- Rotate the AzuraCast API key. An old database backup that held it was public on GitHub before the repos were made private.
