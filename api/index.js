require('dotenv').config();
const express = require('express');
const multer = require('multer');
const nodemailer = require('nodemailer');
const path = require('path');

const app = express();
const upload = multer(); // For parsing multipart/form-data

// Serve static assets from the parent directory (root)
app.use(express.static(path.join(__dirname, '..')));

// Handle contact form submission
app.post(['/forms/contact.php', '/api/index'], upload.none(), async (req, res) => {
  const { name, email, subject, message } = req.body;

  // Basic validation
  if (!name || !email || !subject || !message) {
    return res.status(400).send('Error: All fields are required.');
  }

  console.log(`\n[Contact Form Submission]`);
  console.log(`Name: ${name}`);
  console.log(`Email: ${email}`);
  console.log(`Subject: ${subject}`);
  console.log(`Message: ${message}\n`);

  // Check if Nodemailer credentials are set
  const user = process.env.EMAIL_USER;
  const pass = process.env.EMAIL_PASS;
  const receiver = process.env.RECEIVER_EMAIL || 'priyanshupandey939@gmail.com';

  if (!user || !pass) {
    console.warn('Warning: EMAIL_USER and EMAIL_PASS environment variables are not set. Logging message to console.');
    // Return success to the frontend for development/testing convenience
    return res.send('OK');
  }

  try {
    // Set up Gmail transporter
    const transporter = nodemailer.createTransport({
      service: 'gmail',
      auth: {
        user: user,
        pass: pass
      }
    });

    // Email to the portfolio owner
    const mailOptions = {
      from: `"${name}" <${user}>`,
      replyTo: email,
      to: receiver,
      subject: `Portfolio Contact: ${subject}`,
      text: `You have received a new message from your portfolio contact form.\n\n` +
            `Name: ${name}\n` +
            `Email: ${email}\n\n` +
            `Subject: ${subject}\n\n` +
            `Message:\n${message}`
    };

    // Send the email
    await transporter.sendMail(mailOptions);
    console.log('Email sent successfully to owner.');

    // Auto-responder to the visitor
    try {
      const autoReplyOptions = {
        from: `"Priyanshu Pandey" <${user}>`,
        to: email,
        subject: `Thank you for reaching out, ${name}!`,
        text: `Hi ${name},\n\n` +
              `Thank you for contacting me through my portfolio website. I have received your message regarding "${subject}".\n\n` +
              `I will review your message and get back to you as soon as possible.\n\n` +
              `Best regards,\n` +
              `Priyanshu Pandey\n` +
              `GLA University, Mathura`
      };
      await transporter.sendMail(autoReplyOptions);
      console.log('Auto-reply sent successfully.');
    } catch (autoErr) {
      console.error('Failed to send auto-reply:', autoErr.message);
    }

    res.send('OK');
  } catch (error) {
    console.error('Nodemailer error:', error);
    res.status(500).send(`Error: Failed to send message. Details: ${error.message}`);
  }
});

module.exports = app;
