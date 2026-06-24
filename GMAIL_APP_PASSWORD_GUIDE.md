# Gmail App Password Setup Guide

## 🔐 How to Create a Gmail App Password

The authentication error occurs because Gmail requires an **App Password** instead of your regular password for security reasons.

### Step-by-Step Instructions:

1. **Enable 2-Factor Authentication** (if not already enabled):
   - Go to: https://myaccount.google.com/security
   - Under "Signing in to Google", enable **2-Step Verification**

2. **Generate App Password**:
   - Go to: https://myaccount.google.com/apppasswords
   - Sign in with your Gmail account
   - Select "Mail" as the app
   - Select "Other (Custom name)" as the device
   - Enter a name like "RTMS Security System"
   - Click "Generate"

3. **Copy the 16-character App Password**:
   - You'll get a 16-character code (like `abcd efgh ijkl mnop`)
   - Remove the spaces: `abcdefghijklmnop`

4. **Update Your .env File**:
   - Open `RTMS1/sniffing/.env`
   - Replace your regular password with the app password:
   ```
   EMAIL_PASSWORD=abcdefghijklmnop  # Your 16-character app password
   ```

### Example .env File:
```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_16_character_app_password  # NOT your regular password!
TO_EMAIL=recipient@example.com
```

### Important Notes:

- 🚫 **Never use your regular Gmail password** - it won't work
- ✅ **Use the 16-character app password** without spaces
- 🔒 App passwords are more secure than regular passwords
- 📧 You can create multiple app passwords for different devices/apps
- 🗑️ You can revoke app passwords anytime from Google settings

### Troubleshooting:

If you still get authentication errors:
1. Make sure 2FA is **definitely enabled**
2. Verify you're using the **exact 16-character app password** (no spaces)
3. Check that "Less secure app access" is **NOT enabled** (it should be disabled)
4. Try generating a new app password

### Security Best Practices:
- Use app passwords for all automated email sending
- Regularly rotate app passwords (every 3-6 months)
- Never commit app passwords to version control
- Use different app passwords for different applications

After updating your .env file with the app password, run the test again:
```bash
python email_alert.py
```

The email alerts should now work correctly! 🎉
