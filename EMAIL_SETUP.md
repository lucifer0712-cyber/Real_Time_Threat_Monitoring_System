# Email Alert Setup Guide

## 📧 Configuring Email Alerts

To enable email alerts in your RTMS system, you need to configure your email settings in the `.env` file.

### Step 1: Gmail Setup (Recommended)

1. **Use a Gmail account** for sending alerts
2. **Enable 2-Factor Authentication** on your Gmail account
3. **Generate an App Password**:
   - Go to Google Account Settings → Security
   - Under "Signing in to Google", enable 2-Step Verification
   - Then go to "App passwords"
   - Generate a new app password for "Mail"
   - Use this 16-character password in your `.env` file

### Step 2: Configure .env File

Edit the `.env` file with your email credentials:

```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_16_character_app_password
TO_EMAIL=recipient_email@example.com
```

### Step 3: Test Email Configuration

Run the email test to verify it works:

```bash
python email_alert.py
```

### Alternative Email Providers

If not using Gmail, you may need to adjust SMTP settings:

- **Outlook/Hotmail**: `smtp-mail.outlook.com`, port 587
- **Yahoo**: `smtp.mail.yahoo.com`, port 465 or 587
- **Custom SMTP**: Update SMTP server and port in `email_alert.py`

### Troubleshooting

**Common Issues:**
1. ❌ "Authentication failed" - Use App Password, not regular password
2. ❌ "Connection refused" - Check firewall/antivirus settings
3. ❌ "SMTP not configured" - Verify SMTP server settings

**Security Notes:**
- Never commit `.env` files to version control
- Use app passwords instead of your main password
- Regularly rotate app passwords

### Email Alert Types

The system sends alerts for:
- 🚨 Malicious IP detection
- ⚠️ Suspicious network activity
- 🔒 Failed login attempts
- 📊 System status changes

### Customizing Email Content

You can modify the email templates in `email_alert.py`:
- Change subject lines
- Add more threat details
- Customize formatting
- Add your organization branding

---
**Note**: Email alerts require an active internet connection and proper SMTP configuration.
