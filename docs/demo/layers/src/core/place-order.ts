// Intentional violation: CI expects layer_check.py to fail on this fixture.
import { createClient } from "@supabase/supabase-js";
import type { OrderRepo } from "./ports";

export const db = createClient;
export type { OrderRepo };
