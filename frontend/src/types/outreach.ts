export type OutreachChannel = "email" | "linkedin";
export type OutreachStatus = "draft" | "sent" | "opened" | "replied";

export interface OutreachMessage {
  id: string;
  application_id: string;
  channel: OutreachChannel;
  subject: string | null;
  body: string;
  status: OutreachStatus;
  recipient_email: string | null;
  created_at: string;
  updated_at: string;
}
