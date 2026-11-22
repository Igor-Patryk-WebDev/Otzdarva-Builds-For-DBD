import type { ProfilePerk } from "@/types/profiles.types";

// import { type ComponentPropsWithoutRef, useState } from "react";
import { PerksCountBlock } from "@/components/PerksCountBlock";
import { PerkBlock } from "@/components/PerkBlock";
import { useAltPerksListPortalActions } from "@/hooks/stores/useAltPerksListPortalStore";

type BuildPerksBlockProps = {
  perks: ProfilePerk[];
}

// const Perk = ({
//   perk,
//   clickShowsDetails,
//   onExpandAlts,
// }: {
//   perk: Omit<ProfilePerk, "alts">;
//   /** If true, clicking shows the perk details popup. If false, clicking calls onExpandAlts. */
//   clickShowsDetails: boolean;
//   onExpandAlts?: () => void;
// }) => {
//   const [pinned, setPinned] = useState(false);
//   const [hovered, setHovered] = useState(false);
//   const [detailsHovered, setDetailsHovered] = useState(false);
//   const [isLoaded, setIsLoaded] = useState(false);

//   const visible = pinned && (hovered || detailsHovered);

//   return (
//     <div
//       className="relative group/perk max-h-24.5 aspect-square cursor-pointer"
//       style={{
//         anchorName: "--perk",
//         anchorScope: "--perk",
//       }}
//       onClick={(e) => {
//         e.stopPropagation();
//         const isTouch = window.matchMedia("(hover: none)").matches;
//         if (!isTouch || clickShowsDetails) {
//           // Desktop: always show details on click.
//           // Mobile: only show details when alts are already expanded (or no alts).
//           setHovered(true);
//           setPinned(true);
//         } else {
//           // Mobile, alts not yet expanded → expand them first.
//           onExpandAlts?.();
//         }
//       }}
//       onMouseOver={() => setHovered(true)}
//       onMouseLeave={() => {
//         setHovered(false);
//         if (!detailsHovered) setPinned(false);
//       }}
//     >
//       {!isLoaded && (
//         <div className="absolute inset-0 flex items-center justify-center z-1">
//           <div className="size-12 sm:size-14 bg-neutral-800 animate-pulse rounded-full" />
//         </div>
//       )}
//       <img
//         className={`bg-[url(/images/perk-background-red.png)] bg-cover aspect-square p-[3%] hover:drop-shadow hover:drop-shadow-otz ${visible && "drop-shadow drop-shadow-otz"} ${!isLoaded ? "opacity-0" : "opacity-100"} transition-opacity duration-300`}
//         src={perk.iconUrl}
//         alt={perk.name + " perk icon"}
//         loading="lazy"
//         onLoad={() => setIsLoaded(true)}
//       />
//       <PerkDetails
//         perk={perk}
//         visible={visible}
//         onClose={() => {
//           setHovered(false);
//           setPinned(false);
//           setDetailsHovered(false);
//         }}
//         onMouseEnter={() => setDetailsHovered(true)}
//         onMouseLeave={() => {
//           setDetailsHovered(false);
//           setPinned(false);
//         }}
//       />
//     </div>
//   );
// };

// type PerkDetailsProps = ComponentPropsWithoutRef<"div"> & {
//   perk: Omit<ProfilePerk, "alts">;
//   visible: boolean;
//   onClose?: () => void;
// };

// const PerkDetails = ({ perk, visible, onClose, ...rest }: PerkDetailsProps) => {
//   return (
//     <>
//       {/* Mobile backdrop overlay */}
//       <div
//         className={`fixed inset-0 bg-black/60 backdrop-blur-xs z-9999 sm:hidden ${visible ? "block" : "hidden"
//           }`}
//         onClick={(e) => {
//           e.stopPropagation();
//           onClose?.();
//         }}
//       />
//       <div
//         className={`fixed top-1/2 right-0 -translate-y-1/2 sm:translate-y-0 shadow-2xl shadow-black z-10000 w-full sm:w-150 bg-black ${visible ? "block" : "hidden"
//           } sm:custom-anchor`}
//         {...rest}
//       >
//         <div className='relative overflow-clip px-4 before:content-[""] before:absolute before:w-full before:h-full before:inset-0 before:bg-[url(/images/CharPortrait_roleBG.webp)] before:bg-size-[150%] before:bg-no-repeat before:bg-position-[center_50%] before:killers-filter before:-z-1'>
//           <h3 className="text-xl sm:text-2xl font-bold border-b-2 py-2">
//             {perk.name}
//           </h3>
//           <p className="text-sm sm:text-base font-extralight italic py-2">
//             {perk.obtainment}
//           </p>
//         </div>
//         <div
//           className="bg-neutral-900 border border-t-0 border-neutral-800 p-4 text-xs sm:text-sm"
//           dangerouslySetInnerHTML={{ __html: perk.description ?? "" }}
//         />
//         <p className="absolute block sm:hidden my-1 top-full right-1/2 translate-x-1/2 text-center text-xs text-neutral-400">
//           Click away to close
//         </p>
//       </div>
//     </>
//   );
// };

// const AltsBlock = ({
//   alts,
//   expanded,
// }: {
//   alts: ProfileAlt[];
//   expanded: boolean;
// }) => {
//   return (
//     <div
//       className={`absolute w-full top-full z-4 grid transition-all ${expanded ? "grid-rows-[1fr] opacity-100" : "grid-rows-[0fr] opacity-0"
//         } group-hover/showAlts:grid-rows-[1fr] group-hover/showAlts:opacity-100`}
//     >
//       <div className="overflow-hidden shadow-md shadow-black rounded-bl-lg rounded-br-lg bg-neutral-900 border border-t-0 border-neutral-800 min-h-0">
//         <div className="pb-4">
//           {alts.map((alt) => (
//             <Perk key={alt.name} perk={alt} clickShowsDetails={true} />
//           ))}
//         </div>
//       </div>
//     </div>
//   );
// };

// const PerkBlock = ({ perk }: { perk: ProfilePerk }) => {
//   const hasAlts = perk.alts.length > 0;
//   const [altsExpanded, setAltsExpanded] = useState(false);

//   // Collapse alts when tapping outside this block
//   useEffect(() => {
//     if (!altsExpanded) return;
//     const handleOutsideClick = () => setAltsExpanded(false);
//     document.addEventListener("click", handleOutsideClick);
//     return () => document.removeEventListener("click", handleOutsideClick);
//   }, [altsExpanded]);

//   return (
//     <div className="relative grid grid-cols-[minmax(0,98px)] group/showAlts">
//       <Perk
//         perk={perk}
//         // If alts exist and are NOT yet expanded → click expands them.
//         // Once expanded (or no alts) → click shows details.
//         clickShowsDetails={!hasAlts || altsExpanded}
//         onExpandAlts={hasAlts ? () => setAltsExpanded(true) : undefined}
//       />
//       {hasAlts && (
//         <>
//           <div
//             className={`absolute bg-[url(/images/perk-background-red.png)] flex items-center justify-center bg-contain text-sm rounded-sm rotate-3 pointer-events-none top-0 right-0 translate-x-1/4 aspect-square w-8 transition-all ${altsExpanded ? "opacity-0" : "opacity-100"
//               } group-hover/showAlts:opacity-0`}
//           >
//             <p className="w-full text-center">{`+${perk.alts.length}`}</p>
//           </div>
//           <AltsBlock alts={perk.alts} expanded={altsExpanded} />
//         </>
//       )}
//     </div>
//   );
// };

export const BuildPerksBlock = ({ perks }: BuildPerksBlockProps) => {
  const { openAltPerksListPortal } = useAltPerksListPortalActions();
  return (
    <ul className="flex gap-3 justify-center border-y border-neutral-800 py-2">
      {perks.map((perk) => perk.iconUrl ? (
        <li key={perk.name} className="relative w-full max-w-20 sm:max-w-22">
          <PerkBlock perkUrl={perk.iconUrl} onClick={() => {
            openAltPerksListPortal(perk)
          }} />
          {perk.alts.length > 0 &&
            <PerksCountBlock count={perk.alts.length} />
          }
        </li>
      ) : (
        <li key={perk.name} className="relative">
          <PerkBlock key={perk.name} perkUrl="/images/no_perk.png" className="w-22" />
        </li>
      ))
      }
    </ul>
  );
};
