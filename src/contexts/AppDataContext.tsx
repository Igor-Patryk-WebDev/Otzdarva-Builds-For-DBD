import type { BuildsData } from "@/types/builds.types";
import type { ProfilesData } from "@/types/profiles.types";
import type { ScrapeData } from "@/types/scrape.types";

import { type ReactNode, createContext, useContext } from "react"
import { useBuildsJSON } from "@/hooks/queries/useBuildsJSON"
import { useScrapeJSON } from "@/hooks/queries/useScrapeJSON";
import { useProfilesJSON } from "@/hooks/queries/useProfilesJSON";
import { Loader } from "@/components/shared/Loader";

type AppDataContextType = {
  builds: BuildsData,
  scrape: ScrapeData,
  profiles: ProfilesData | null,
}

type AppDataProviderProps = {
  children: ReactNode
}

const AppDataContext = createContext<AppDataContextType>(undefined!)

export const useBuilds = () => {
  const { builds } = useContext(AppDataContext);
  return builds
}

export const useScrape = () => {
  const { scrape } = useContext(AppDataContext);
  return scrape
}

export const useProfiles = (): ProfilesData | null => {
  const { profiles } = useContext(AppDataContext);
  return profiles
}

export const AppDataProvider = ({ children }: AppDataProviderProps) => {
  const { data: builds, isLoading: buildsLoading, error: buildsError } = useBuildsJSON();
  const { data: scrape, isLoading: scrapeLoading, error: scrapeError } = useScrapeJSON();
  const { data: profiles, isLoading: profilesLoading, error: profilesError } = useProfilesJSON();

  if (buildsError) console.error(buildsError);
  if (scrapeError) console.error(scrapeError);
  if (profilesError) console.error(profilesError);

  const isLoading = buildsLoading || scrapeLoading || profilesLoading

  if (isLoading || !builds || !scrape) return <Loader />

  return (
    <AppDataContext value={{ builds, scrape, profiles: profiles ?? null }}>
      {children}
    </AppDataContext>
  )
}