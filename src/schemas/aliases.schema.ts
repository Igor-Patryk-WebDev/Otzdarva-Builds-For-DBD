import z from "zod";

export const aliasesSchema = z.record(z.string(), z.array(z.string()));
