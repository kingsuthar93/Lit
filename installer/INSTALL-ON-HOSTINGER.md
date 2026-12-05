# Install the Litpax website on Hostinger

About 10 minutes. You need: your Hostinger login, and the file `litpax-installer.php` (about 4.4 MB).
Works on Hostinger Premium, Business and Cloud web hosting. Also works on any cPanel host.

## 1. Point the domain and turn on SSL
1. hPanel → **Websites** → add or select your domain (e.g. litpaxtechnology.com).
2. hPanel → **Security → SSL** → make sure the free SSL certificate is **Active** for the domain. (It can take a few minutes after the domain starts pointing to Hostinger.)
3. hPanel → **Advanced → PHP Configuration** → choose **PHP 8.2** or **8.3**. In the **PHP extensions** tab, make sure `pdo_mysql`, `mbstring`, `zip`, `curl` and `gd` are ticked (they are by default).

## 2. Create the database
1. hPanel → **Databases → Management**.
2. Enter a database name (e.g. `litpax`), a username (e.g. `admin`) and a strong password. Click **Create**.
3. Note the full names Hostinger shows. They have a prefix, e.g. **`u123456789_litpax`** and **`u123456789_admin`**. The host is **`localhost`**.

## 3. Upload the installer
1. hPanel → **Files → File Manager** → open `public_html` for your domain.
2. Click **Upload** and choose `litpax-installer.php`. Wait until the upload finishes.

## 4. Run it
1. Open **`https://yourdomain/litpax-installer.php`** in your browser.
2. **Step 1 – Check & unpack.** Every line should be green. Hostinger's placeholder page (`default.php`) is moved into a `_old_site_…` backup folder automatically. Keep **"Always use the secure address (https)"** ticked, tick **Unpack**, and click **Install**.
3. **Step 2 – Database & admin.** Enter the database name, user and password from step 2 (host `localhost`, port `3306`), your website address, and your own admin login (password of 10+ characters). Click **Install**.
4. **Done.** The installer files delete themselves.

## 5. Add the scheduled job (for the blog autopilot)
1. hPanel → **Advanced → Cron Jobs**.
2. Choose **Custom**, paste the command shown on the "All set" screen. It looks like:
   `/usr/bin/php /home/u123456789/domains/yourdomain.com/public_html/lpx/cron.php`
3. Set it to run **every hour** (minute `0`, every hour, every day, every month, every weekday) and **Save**.

You can also copy the command later from Admin → **Blog autopilot → Settings**.

## 6. First things in the admin (`https://yourdomain/admin/`)
- **Settings** → enter the email(s) that should get enquiry alerts → **Send test email**. If it goes to spam, hPanel → **Emails** → create an address on your domain (e.g. website@yourdomain) and put it in **Send alerts from**.
- **Team** → add your staff with their roles.
- **Blog autopilot** → press **Check for new articles**: the 6 week-1 articles appear on the schedule.
- Open the website on your phone and send a test enquiry; it should appear under **Enquiries**.

## If something goes wrong
| You see | Do this |
|---|---|
| A red ✕ in step 1 | hPanel → Advanced → PHP Configuration: switch PHP version or tick the missing extension, then reload the page. |
| "Could not connect to the database" | Use the full prefixed names (`u123…_litpax`), host `localhost`, and the password you set. You can change the password in Databases → Management. |
| "This installer file is incomplete" | The upload was cut off. Delete it and upload again. |
| Old Hostinger page still shows | Clear the browser cache. If you use Hostinger CDN, purge it in hPanel → Performance → CDN. |
| "Too many redirects" after enabling https | In File Manager edit `.htaccess` and put `#` back in front of the 3 lines between `LPX-HTTPS-START` and `LPX-HTTPS-END`. |
| Want to start again | In File Manager delete `lpx/config.php` and `lpx/installed.lock`, empty the database tables in phpMyAdmin, and upload the installer again. |

Your original Hostinger `.htaccess` (if there was one) is kept as `.htaccess.before-litpax`.
