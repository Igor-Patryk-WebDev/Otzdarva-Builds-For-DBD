import type { AliasesData } from "@/types/aliases.types";

import { aliasesSchema } from "@/schemas/aliases.schema";
import { useQuery } from "@tanstack/react-query";

export const useAliasesJSON = () => {
  return useQuery<AliasesData>({
    queryKey: ["aliases"],
    queryFn: async () => {
      const res = await fetch("/data/aliases.json", { cache: "no-store" });
      return aliasesSchema.parse(await res.json());
    }
  });
};
