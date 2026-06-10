export interface Job {
  id: string;
  title: string;
  company: string;
  location: string | null;
  description: string;
  requirements: Record<string, unknown>;
  salary_min: number | null;
  salary_max: number | null;
  source_url: string | null;
  created_at: string;
  updated_at: string;
}

export interface JobMatch extends Job {
  match_score: number;
}
