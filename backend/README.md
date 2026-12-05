# Litpax website + backend

Your designed website plus a private admin panel at `/admin/` for enquiries, dealers, products, blog, SEO and settings. Built for ordinary cPanel shared hosting with PHP and MySQL. Nothing extra to install.

## What it does

| Area | What staff can do |
|---|---|
| **Enquiries** | Every quote form, contact form and catalogue list is saved before WhatsApp opens. Filter, search, change status (New → Contacted → Quoted → Won/Lost), assign to a person, add notes, reply on WhatsApp or call in one tap, export to Excel (CSV). An email alert goes out for each new enquiry. |
| **Dealers** | Applications from the new `/dealers` page. Approve, add notes, and choose who appears in the public dealer list. |
| **Products** | Edit name, photo, badge, key specs and order. The online catalogue (`/catalogue`) rebuilds from these records straight away. |
| **Blog** | Write, schedule and publish articles at `/blog`, with cover image and SEO fields. Five starter articles are published on install (lithium vs lead-acid, 51.2V 150Ah guide, 51.2V or 60V, inverter backup sizing, environmental impact). |
| **Blog autopilot** | Six new articles a week, published one a day (Mon–Sat) without anyone pressing a button. Article packs are written each week and placed in the GitHub repository (`articles/`); the site fetches them and schedules each article. No API key or paid service needed. Preview, edit, hold or publish early from the Schedule tab, or switch to review mode. 60 researched keywords (6 in Hindi) are tracked, and the Rankings tab imports Google Search Console positions. |
| **SEO** | Title, description, share image and noindex for every page, plus redirects, `robots.txt` and an automatic `sitemap.xml`. Structured data for Google (Organization, WebSite, LocalBusiness, breadcrumbs, blog articles) is added automatically with your live domain. A "needs attention" list flags weak titles and descriptions. |
| **Settings** | Change phone and WhatsApp numbers once and they update on every page. Alert emails, top banner, Google Analytics 4 and Search Console. |
| **Team** | Separate logins with roles, plus an activity log of who changed what. |

### Roles

| Role | Can open |
|---|---|
| Administrator | Everything, including settings, team and deleting records |
| Sales | All enquiries and dealers, can assign enquiries |
| Service | Only enquiries assigned to them or not yet assigned |
| Content editor | Products, blog and SEO. No customer data |

## Easiest: one-file installer (Hostinger, cPanel, any PHP host)

Upload `litpax-installer.php` into `public_html` with File Manager, open `https://yourdomain/litpax-installer.php`, and follow the steps. It checks the server, moves the host's placeholder page aside, unpacks the site, connects the database, creates your admin login, and deletes itself. Step-by-step for Hostinger: `INSTALL-ON-HOSTINGER.md`.

## Install on cPanel by hand (about 15 minutes)

1. **Create the database.** cPanel → *MySQL® Databases*: create a database (e.g. `litpax`), create a user with a strong password, then *Add User to Database* with **ALL PRIVILEGES**. Note the full names cPanel shows, such as `cpuser_litpax`.
2. **Check PHP.** cPanel → *Select PHP Version* (or *MultiPHP Manager*): choose **PHP 8.1 or newer** (7.4 works). Make sure `pdo_mysql`, `mbstring` and `gd` are ticked.
3. **Upload.** cPanel → *File Manager* → `public_html`. Upload `litpax-website-backend.zip` and *Extract*. Move the **contents** of the extracted `public_html` folder into your real `public_html`, so `router.php`, `admin/`, `site/` sit directly inside it. Turn on *Show hidden files* and confirm the `.htaccess` files came across.
4. **Run the installer.** Open `https://yourdomain/install.php`, enter the database details from step 1, your website address and your own admin login. It creates the tables and imports the products, page titles and redirects.
5. **Delete `install.php`** in File Manager. The installer refuses to run twice, but the file should not stay on the server.
6. **Log in** at `https://yourdomain/admin/`. Go to **Settings** → enter the alert email(s) → *Send test email*. If it lands in spam, set up SPF and DKIM in cPanel → *Email Deliverability*.
7. **Add your team** under **Team**, each with their own role.
8. **SSL.** Once the free AutoSSL certificate shows as active, open `public_html/.htaccess` and remove the `#` from the three "Force HTTPS" lines.

### Before launch checklist
- Submit `https://yourdomain/sitemap.xml` in Google Search Console (paste the verification code in **Settings → Google**).
- Add the GA4 measurement ID in **Settings** if you use Google Analytics.
- Open **SEO & pages → Needs attention** and fix what it lists.
- Review the privacy policy at `/privacy` (editable in **Settings**).
- Send a real test enquiry from a phone and check it appears in **Enquiries** and in your inbox.

## Folder layout

```
public_html/
  router.php        every public address passes through here
  .htaccess         clean URLs, security, caching
  install.php       one-time installer (delete after use)
  admin/            the admin panel
  api/              enquiry.php (form saves), event.php (call/WhatsApp tap counts)
  assets/           img/ and media/ (page photos, home video, 3D viewer), docs/ (PDFs), forms.js, admin files
  site/             the designed pages (not reachable directly)
  uploads/          images uploaded in the admin (scripts blocked)
  lpx/              code, schema, config.php (blocked from the web)
```

## How enquiries are captured

Each page still opens WhatsApp exactly as before. `assets/forms.js` adds one step: just before WhatsApp opens, it sends the same details to `api/enquiry.php` in the background. If the server is ever down, the visitor's WhatsApp still works; you only miss the saved copy. Taps on call, WhatsApp, email and directions links are counted (no personal data) so the dashboard can show which pages bring calls.

Protection: per-IP rate limits, duplicate detection (double taps within 3 minutes are merged), honeypot field on the dealer form, same-site check on the API, CSRF tokens on every admin form, login lockout after 5 wrong passwords in 15 minutes, hashed passwords, and uploads limited to real JPG/PNG/WebP/GIF images up to 6 MB.

## Blog autopilot setup (5 minutes)

1. cPanel → **Cron Jobs** → **Once Per Hour**, with the command shown in Admin → **Blog autopilot → Settings** (`php /home/USER/public_html/lpx/cron.php`). No cron? Use the secret web address shown there with any free cron service.
2. In Admin → **Settings**, make sure the alert email is set: the team gets a "published today" email.
3. That's it. Every 6 hours the site checks `articles/index.json` in the GitHub repository and schedules any new articles. You can also press **Check for new articles**, or upload a pack file by hand.
4. Monthly: export **Performance → Queries** from Google Search Console and upload `Queries.csv` in **Blog autopilot → Rankings**.

Scheduled articles go live at their time even if cron is not set up; cron only fetches new packs and sends the emails. The server needs outbound HTTPS (PHP cURL or allow_url_fopen), which cPanel hosts normally allow.

## Things to know

- **Page speed.** Photos, the home video and the 3D viewer are separate files in `assets/`, so pages download about 100–200 KB (compressed) instead of up to 2 MB, and browsers cache images between pages.

- **Product pages are designed pages.** The admin controls the product records that power the catalogue, plus each page's SEO and the phone numbers. Changing the text or photos *inside* a designed product page still means editing its file in `site/`. To add a brand-new designed page, upload the `.html` into `site/` and give it an address in **SEO & pages → Publish a new designed page**.
- **Links that were not built yet** (`/dealer-enquiry`, `/oem-enquiry`, `/solutions/*`, `/service-support`, `/warranty-support`, `/resources`, `/downloads`, old blog links) redirect to the closest existing page. Change them any time in **Redirects**.
- **Backups.** cPanel → *Backup* (or JetBackup): download a database backup weekly and a full home-folder backup monthly. The database holds all enquiries.
- **Moving domains** (e.g. staging → litpaxtechnology.com): edit `base_url` in `lpx/config.php`.
- **Forgotten password.** Another administrator resets it in **Team**. If the only admin is locked out, run this in cPanel → phpMyAdmin (replace the email), then log in with `ChangeMe12345` and change it in **My account**:
  `UPDATE users SET pass = '$2y$10$lQ8lRbGXgN989R02zl/t3O0PTbUbj8QlJNfWkxvupsBfwRC5.r6V6' WHERE email = 'you@example.com';`

## Local testing (developers)

```
cd public_html
php install.php --sqlite=/tmp/litpax.sqlite --name=Admin --email=admin@test.local --pass=Admin12345 --url=http://127.0.0.1:8080
php -S 127.0.0.1:8080 router.php
```
Delete `lpx/config.php` and `lpx/installed.lock` before packaging for a server.
