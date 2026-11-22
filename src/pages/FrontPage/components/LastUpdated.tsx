import { useScrapeJSON } from "@/hooks/queries/useScrapeJSON"

export const LastUpdated = () => {
  const { data: scrape } = useScrapeJSON();

  const patchNumber = scrape?.other?.patchNumber;
  const scrapeRequestUNIX = scrape?.other?.scrapeRequestUNIX;

  const formatedDate = scrapeRequestUNIX
    ? new Date((scrapeRequestUNIX) * 1000).toLocaleDateString()
    : undefined;

  return (
    <div className="flex flex-col items-center mb-4 sm:mb-8 text-neutral-400 text-xs sm:text-sm">
      <p className="">
        Game version: {patchNumber ?? "--.-.-"}
      </p>
      <p className="">
        Last updated: {formatedDate ?? "--.--.----"}
      </p>
    </div>
  )
}