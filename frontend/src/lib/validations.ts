import { z } from "zod";

export const loginSchema = z.object({
  email: z.string().email("Invalid email"),
  password: z.string().min(8, "Password must be at least 8 characters"),
});

export const registerSchema = loginSchema.extend({
  full_name: z.string().min(2, "Name is required"),
});

export const resumeSchema = z.object({
  title: z.string().min(1, "Title is required"),
  raw_text: z.string().min(50, "Resume text is too short"),
});

export type LoginSchema = z.infer<typeof loginSchema>;
export type RegisterSchema = z.infer<typeof registerSchema>;
export type ResumeSchema = z.infer<typeof resumeSchema>;
