/**
 * Supabase client — used ONLY for authentication (signup, login, session,
 * getting the current JWT). Per the architecture rule from Milestone 0,
 * this app never queries Postgres or Storage directly through Supabase;
 * all business data goes through the FastAPI backend via api-client.ts.
 *
 * Implemented fully in Milestone 1 once auth is built. Wired up now so the
 * env vars and dependency are in place from the start.
 */
import { createClient } from "@supabase/supabase-js";

const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL ?? "";
const supabaseAnonKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY ?? "";

export const supabase = createClient(supabaseUrl, supabaseAnonKey);
