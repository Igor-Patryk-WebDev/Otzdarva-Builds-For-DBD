import { useMutation } from "@tanstack/react-query";

export interface TestResponse {
  success: boolean;
  status?: string;
  message?: string;
  runId?: number | null;
  error?: string;
  githubStatus?: number;
}

const requestTest = async (): Promise<TestResponse> => {
  const response = await fetch("/api/request_test.php", {
    method: "POST",
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
      "X-Requested-With": "XMLHttpRequest",
    },
  });

  const raw = await response.text();

  console.log("HTTP Status:", response.status);
  console.log("Content-Type:", response.headers.get("Content-Type"));
  console.log("Raw Response:", raw);

  let data: TestResponse;

  try {
    data = JSON.parse(raw);
  } catch {
    throw new Error(`Invalid JSON response (HTTP ${response.status}).`);
  }

  if (!response.ok || !data.success) {
    throw new Error(data.error || "Failed to request diagnostics.");
  }

  return data;
};

export const useTestRequest = () => {
  return useMutation<TestResponse, Error>({
    mutationFn: requestTest,
    retry: false,
  });
};
