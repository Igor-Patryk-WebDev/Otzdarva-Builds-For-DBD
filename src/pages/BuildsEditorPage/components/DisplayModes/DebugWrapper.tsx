import { useState } from "react";
import { Icon } from "@/components/shared/Icon";
import { useTestRequest } from "@/hooks/debug/useTestRequest";
import {
  useTestStatus,
  type TestRunRef,
  type TestStatusResponse,
} from "@/hooks/debug/useTestStatus";

const getStepLabel = (
  data: TestStatusResponse | undefined,
  stepName: string,
) => {
  const step = data?.steps.find((s) => s.name === stepName);

  if (!step) return "waiting";
  if (step.status !== "completed")
    return step.status === "in_progress" ? "running" : "waiting";
  return step.conclusion ?? "waiting";
};

type SuitePanelProps = {
  title: string;
  label: string;
  output: string | undefined;
  isActive: boolean;
};

const SuitePanel = ({ title, label, output, isActive }: SuitePanelProps) => (
  <div className="flex flex-col w-100 h-150 bg-neutral-900 rounded-xl border border-neutral-800 overflow-hidden">
    <div className="flex items-center justify-between px-4 py-3 border-b border-neutral-800">
      <h3 className="text-neutral-100">{title}</h3>
    </div>
    <pre className="flex-1 overflow-auto p-4 text-xs text-neutral-300 whitespace-pre-wrap font-mono">
      {output ||
        (!isActive
          ? "Run tests to see output."
          : label === "skipped"
            ? "Skipped."
            : label === "waiting" || label === "running"
              ? "Waiting for results..."
              : "No output.")}
    </pre>
  </div>
);

export const DebugWrapper = () => {
  const [run, setRun] = useState<TestRunRef | null>(null);

  const {
    mutate: requestTests,
    error: requestError,
    isPending: isRequesting,
  } = useTestRequest();
  const { data: status, error: statusError } = useTestStatus(run);

  const isRunning =
    run !== null && !statusError && status?.status !== "completed";
  const error = requestError ?? statusError;

  const handleRunTests = () => {
    const since = new Date().toISOString();

    requestTests(undefined, {
      onSuccess: (data) => setRun({ runId: data.runId ?? null, since }),
    });
  };

  return (
    <div className="flex flex-col gap-4 px-32 center">
      <div className="flex flex-col gap-2 max-w-204 text-sm text-neutral-400 text-center">
        <h2 className="text-lg text-neutral-100">Application Diagnostics</h2>
        <p>
          Spins up a fresh copy of the app on GitHub Actions and puts it through
          its paces, so you know everything works before players notice it
          doesn't. A run takes about a minute.
        </p>
        <p>
          <span className="text-neutral-200">Main Tests</span> check the core of
          the site. API connection, creating, editing and deleting builds and
          announcements, logging in, and whether the admin panel stays locked
          against unauthorized access and session tampering.
        </p>
        <p>
          <span className="text-neutral-200">Integration Tests</span> look
          beyond our own server. They make sure the Dead by Daylight Wiki is
          reachable and that the scraper still returns valid perk and character
          data.
        </p>
      </div>
      <div className="flex gap-4">
        <SuitePanel
          title="Main Tests"
          label={getStepLabel(status, "Run Critical Tests")}
          output={status?.suites.critical}
          isActive={run !== null}
        />
        <SuitePanel
          title="Integration Tests"
          label={getStepLabel(status, "Run Integration Tests")}
          output={status?.suites.integration}
          isActive={run !== null}
        />
      </div>
      <div className="flex flex-col items-center gap-4">
        <button
          type="button"
          onClick={handleRunTests}
          disabled={isRequesting || isRunning}
          className="self-start flex items-center p-2 rounded-xl border border-otz bg-linear-90 from-otz/70 to-neutral-900/40 hover:bg-otz/80 active:bg-otz/80 backdrop-blur-sm transition-all duration-200 text-neutral-200 cursor-pointer shadow-lg group disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <div className="grid transition-[grid-template-columns] grid-cols-[1fr] px-2">
            <span className="text-xs font-medium block text-nowrap">
              {isRequesting || isRunning ? "Running..." : "Run tests"}
            </span>
          </div>
          <Icon
            icon="ArrowRight"
            className="size-5 transition-transform duration-200 group-hover:scale-110 text-neutral-100"
          />
        </button>
        {run !== null && !statusError && (
          <p className="text-sm text-neutral-400">
            Workflow:{" "}
            {status?.status === "completed"
              ? (status.conclusion ?? "completed")
              : (status?.status ?? "pending").replace("_", " ")}
          </p>
        )}
        {status?.htmlUrl && (
          <a
            href={status.htmlUrl}
            target="_blank"
            rel="noreferrer"
            className="text-sm text-otz hover:underline"
          >
            Open on GitHub
          </a>
        )}
        {error && <p className="text-sm text-red-400">{error.message}</p>}
      </div>
      {status?.errors && status.errors.length > 0 && (
        <ul className="text-sm text-red-400 list-disc pl-5">
          {status.errors.map((message, index) => (
            <li key={index}>{message}</li>
          ))}
        </ul>
      )}
    </div>
  );
};
