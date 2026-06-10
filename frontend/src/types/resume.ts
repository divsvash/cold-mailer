export interface Resume {
  id: string;
  user_id: string;
  title: string;
  is_primary: boolean;
  parsed_data: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}
