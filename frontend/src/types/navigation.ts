export type AppRoute = {
  label: string;
  path: string;
  description: string;
};

export const appRoutes: AppRoute[] = [
  { label: "Overview", path: "/", description: "Workspace overview and reliability pulse" },
  { label: "Projects", path: "/projects", description: "Manage instrumented AI applications" },
  { label: "Traces", path: "/traces", description: "Inspect requests, responses, and context" },
  { label: "Evaluations", path: "/evaluations", description: "Review evaluator outcomes and quality" },
  { label: "Findings", path: "/findings", description: "Investigate detected reliability and security signals" },
  { label: "Settings", path: "/settings", description: "Configure workspace preferences" }
];
