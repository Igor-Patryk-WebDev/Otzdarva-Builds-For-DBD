import type { DbdRole, ProfileData } from '@/types/profiles.types';
import type { ReactNode } from 'react';

import { useProfiles } from '@/contexts/AppDataContext';

type ProfilesWrapperProps = {
  children: (profile: ProfileData) => ReactNode;
  role: DbdRole;
  searchQuery?: string;
}

export const ProfilesWrapper = ({ children, role, searchQuery = '' }: ProfilesWrapperProps) => {
  const profiles = useProfiles();

  if (!profiles) return (
    <div className='flex flex-col items-center'>
      <h3 className='text-4xl font-bold uppercase text-red-500 mb-1'>Something went wrong</h3>
      <p>Builds were not loaded properly! Please, inform us ASAP!</p>
    </div>
  );

  const roleProfiles = profiles[role];

  if (!roleProfiles) return null;

  const lowercaseQuery = searchQuery.trim().toLowerCase();

  const filteredProfiles = lowercaseQuery
    ? roleProfiles.filter((profile) =>
      profile.aliases.some((alias) =>
        alias.toLowerCase().includes(lowercaseQuery)
      )
    )
    : roleProfiles;

  return (
    filteredProfiles.map((profile) => children(profile))
  );
}