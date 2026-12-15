import { useQuery } from "@tanstack/react-query";

export type TestStep = {
  name: string;
  status: string;
  conclusion: string | null;
};

export type TestStatusResponse = {
  success: boolean;
  runId: number | null;
  status: "pending" | "queued" | "in_progress" | "completed" | (string & {});
  conclusion: string | null;
  htmlUrl: string | null;
  steps: TestStep[];
  suites: Partial<Record<"critical" | "integration", string>>;
  errors: string[];
  error?: string;
  githubStatus?: number;
};

export type TestRunRef = {
  runId: number | null;
  since: string;
};

const POLL_INTERVAL_MS = 5000;

const fetchTestStatus = async ({ runId, since }: TestRunRef): Promise<TestStatusResponse> => {
  const params = new URLSearchParams(runId != null ? { runId: String(runId) } : { since });

  const response = await fetch(`/api/test_status.php?${params}`, {
    credentials: "include",
    headers: { "X-Requested-With": "XMLHttpRequest" },
  });

  let data: TestStatusResponse;

  try {
    data = await response.json();
  } catch {
    throw new Error(`Invalid JSON response (HTTP ${response.status}).`);
  }

  if (!response.ok || !data.success) {
    const githubStatus = data.githubStatus ? ` (GitHub ${data.githubStatus})` : "";
    throw new Error((data.error || "Failed to fetch diagnostics status.") + githubStatus);
  }

  return data;
};

/** Polls the diagnostics run until GitHub reports it as completed. */
export const useTestStatus = (run: TestRunRef | null) => {
  return useQuery<TestStatusResponse, Error>({
    queryKey: ["test-status", run?.runId ?? null, run?.since ?? null],
    queryFn: () => fetchTestStatus(run!),
    enabled: run !== null,
    retry: false,
    refetchOnWindowFocus: false,
    refetchInterval: (query) =>
      query.state.data?.status === "completed" || query.state.error ? false : POLL_INTERVAL_MS,
  });
};
