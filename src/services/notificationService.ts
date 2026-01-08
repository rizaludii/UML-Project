export class NotificationService {
    sendEmail(to: string, subject: string, message: string): void {
        // Logic to send an email
        console.log(`Email sent to ${to} with subject "${subject}"`);
    }

    sendSMS(to: string, message: string): void {
        // Logic to send an SMS
        console.log(`SMS sent to ${to}: "${message}"`);
    }
}