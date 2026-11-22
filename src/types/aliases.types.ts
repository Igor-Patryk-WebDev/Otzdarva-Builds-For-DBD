import type z from "zod";
import type { aliasesSchema } from "@/schemas/aliases.schema";

export type AliasesData = z.infer<typeof aliasesSchema>

