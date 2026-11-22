import type { ProfilesData } from '@/types/profiles.types';

import { useQuery } from '@tanstack/react-query';

export const useProfilesJSON = () => {
  return useQuery<ProfilesData | null>({
    queryKey: ['profiles'],
    queryFn: async () => {
      try {
        const res = await fetch('/data/profiles.json', { cache: 'no-store' });
        if (!res.ok) {
          return null;
        }
        return (await res.json()) as ProfilesData;
      } catch {
        return null;
      }
    },
    retry: false,
  });
};
