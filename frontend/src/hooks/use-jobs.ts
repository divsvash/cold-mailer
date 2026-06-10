"use client";
import { useQuery } from "@tanstack/react-query";
import apiClient from "@/lib/api-client";
import type { JobMatch, PaginatedResponse } from "@/types";

export function useMatchedJobs() {
  return useQuery({
    queryKey: ["jobs", "match"],
    queryFn: () =>
      apiClient.get<JobMatch[]>("/jobs/match").then((r) => r.data),
  });
}

export function useJobs(page = 1, size = 20) {
  return useQuery({
    queryKey: ["jobs", { page, size }],
    queryFn: () =>
      apiClient
        .get<PaginatedResponse<JobMatch>>("/jobs", { params: { page, size } })
        .then((r) => r.data),
  });
}
