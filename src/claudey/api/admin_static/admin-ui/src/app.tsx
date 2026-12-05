import * as React from "react";
import { useCallback, useState } from "react";
import { BarChart3, Boxes, MessageSquareText, Moon, SlidersHorizontal, Sun } from "lucide-react";

import { Sidebar, type SidebarItem } from "@/components/shared/layout/sidebar";
import { SidebarBudget } from "@/components/shared/layout/sidebar-budget";
import { UsageView } from "@/components/app/views/usage-view";
import { ProvidersView } from "@/components/app/views/providers-view";
import { ModelConfigView } from "@/components/app/views/model-config-view";
import { MessagingView } from "@/components/app/views/messaging-view";
import { Button } from "@/components/ui/shadcn/button";
import { Toaster } from "@/components/ui/shadcn/sonner";
import { TooltipProvider } from "@/components/ui/shadcn/tooltip";
import { useJson } from "@/hooks/use-json";
import type { DashboardPayload } from "@/api/types";

const VIEWS: SidebarItem[] = [
  { id: "usage", label: "Usage", icon: <BarChart3 size={18} strokeWidth={2} /> },
  { id: "providers", label: "Providers", icon: <Boxes size={18} strokeWidth={2} /> },
  { id: "model_config", label: "Model Config", icon: <SlidersHorizontal size={18} strokeWidth={2} /> },
  { id: "messaging", label: "Messaging", icon: <MessageSquareText size={18} strokeWidth={2} /> },
];

export function App() {
  const [activeId, setActiveId] = useState<string>("usage");
  const [dark, setDark] = useState<boolean>(() => {
    try {
      return document.documentElement.classList.contains("dark");
    } catch {
      return false;
    }
  });
  const dashboard = useJson<DashboardPayload>("/admin/api/dashboard");

  const navigate = useCallback((id: string) => {
    setActiveId(id);
    window.location.hash = id;
  }, []);

  React.useEffect(() => {
    const applyHash = () => {
      const id = window.location.hash.replace("#", "");
      if (VIEWS.some((view) => view.id === id)) setActiveId(id);
    };
    applyHash();
    window.addEventListener("hashchange", applyHash);
    return () => window.removeEventListener("hashchange", applyHash);
  }, []);

  const toggleTheme = useCallback(() => {
    setDark((prev) => {
      const next = !prev;
      document.documentElement.classList.toggle("dark", next);
      try {
        localStorage.setItem("claudey.theme", next ? "dark" : "light");
      } catch {
        /* session-only is fine */
      }
      return next;
    });
  }, []);

  return (
    <TooltipProvider>
      <div className="flex h-screen w-full overflow-hidden bg-canvas text-ink">
        <Sidebar
          items={VIEWS}
          activeId={activeId}
          onNavigate={navigate}
          footer={
            <SidebarBudget
              monthlySpendUsd={dashboard.data?.monthly_spend_usd ?? 0}
              monthlyLimitUsd={dashboard.data?.monthly_limit_usd ?? 0}
              onStatClick={() => navigate("usage")}
            />
          }
        />

        <div className="flex min-w-0 flex-1 flex-col">
          <header className="flex h-16 shrink-0 items-center justify-end border-b border-hairline bg-canvas/80 px-6 backdrop-blur-sm">
            <div className="flex items-center gap-2">
              <Button variant="utility" size="sm" onClick={toggleTheme} aria-label="Toggle dark mode">
                {dark ? <Sun size={14} /> : <Moon size={14} />}
              </Button>
            </div>
          </header>

          <main className="flex min-h-0 flex-1 flex-col overflow-hidden">
            {activeId === "providers" && <ProvidersView />}
            {activeId === "model_config" && <ModelConfigView />}
            {activeId === "messaging" && <MessagingView />}
            {activeId === "usage" && <UsageView />}
          </main>
        </div>
      </div>

      <Toaster />
    </TooltipProvider>
  );
}
