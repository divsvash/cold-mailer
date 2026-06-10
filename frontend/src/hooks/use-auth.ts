"use client";
import { useMutation } from "@tanstack/react-query";
import { useRouter } from "next/navigation";
import apiClient from "@/lib/api-client";
import { useAuthStore } from "@/store/auth.store";
import type { LoginSchema, RegisterSchema } from "@/lib/validations";
import type { TokenResponse } from "@/types";

export function useLogin() {
  const { setAuth } = useAuthStore();
  const router = useRouter();

  return useMutation({
    mutationFn: (data: LoginSchema) =>
      apiClient.post<TokenResponse>("/auth/login", data).then((r) => r.data),
    onSuccess: (data) => {
      // TODO: fetch user profile and call setAuth
      router.push("/dashboard");
    },
  });
}

export function useRegister() {
  const router = useRouter();

  return useMutation({
    mutationFn: (data: RegisterSchema) =>
      apiClient.post<TokenResponse>("/auth/register", data).then((r) => r.data),
    onSuccess: () => router.push("/dashboard"),
  });
}
