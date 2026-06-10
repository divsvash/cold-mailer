"use client";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import apiClient from "@/lib/api-client";
import type { Application, PaginatedResponse } from "@/types";

export function useApplications() {
  return useQuery({
    queryKey: ["applications"],
    queryFn: () =>
      apiClient.get<PaginatedResponse<Application>>("/applications").then((r) => r.data),
  });
}

export function useUpdateApplication() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, ...payload }: Partial<Application> & { id: string }) =>
      apiClient.patch<Application>(`/applications/${id}`, payload).then((r) => r.data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["applications"] }),
  });
}
