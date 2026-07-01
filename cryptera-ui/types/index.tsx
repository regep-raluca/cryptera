export type Message = {
  id: string;
  text: string;
  sender: "user" | "cryptera";
};

export type DashboardType = "NONE" | "SYMMETRIC" | "HASH" | "RSA";

export interface RasaResponse {
  recipient_id: string;
  text?: string;
  custom?: {
    command?: string;
    algorithm?: string;
    mode?: string;
    input_text?: string;
    results?: Record<string, {
      digest?: string;
      ciphertext?: string;
      time: number;
      bits?: number;
      key_size?: number;
      encrypted_size_bytes?: number;
      complexity?: string;
    }>;
  };
}