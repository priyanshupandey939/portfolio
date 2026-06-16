require('dotenv').config({ path: require('path').join(__dirname, '../.env') });
const nodemailer = require('nodemailer');

const user = process.env.EMAIL_USER;
const pass = process.env.EMAIL_PASS;
const receiver = process.env.RECEIVER_EMAIL;

console.log('--- Email Setup Verification ---');
console.log(`Port Configured: ${process.env.PORT || 3000}`);
console.log(`EMAIL_USER defined: ${user ? 'Yes (' + user + ')' : 'No'}`);
console.log(`EMAIL_PASS defined: ${pass ? 'Yes (hidden)' : 'No'}`);
console.log(`RECEIVER_EMAIL: ${receiver || 'Not set (defaults to priyanshupandey939@gmail.com)'}`);

if (!user || !pass) {
  console.error('\nError: EMAIL_USER or EMAIL_PASS is missing in the .env file.');
  process.exit(1);
}

// Configure SMTP connection test
const transporter = nodemailer.createTransport({
  service: 'gmail',
  auth: {
    user: user,
    pass: pass
  }
});

console.log('\nTesting SMTP connection to Gmail...');
transporter.verify((error, success) => {
  if (error) {
    console.error('\nVerification Failed!');
    console.error(`Error details: ${error.message}`);
    console.error('\nPlease double check:');
    console.error('1. The EMAIL_USER is your full Gmail address.');
    console.error('2. The EMAIL_PASS is a 16-character Google App Password (not your main password).');
    console.error('3. 2-Step Verification is enabled on your Google Account.');
    process.exit(1);
  } else {
    console.log('\nSuccess! SMTP connection is verified. Nodemailer is ready to send emails.');
    process.exit(0);
  }
});
