import { useLocation } from "react-router-dom";
import { StatePanel } from "../components/StatePanel";
import { appRoutes } from "../types/navigation";

const pageContent: Record<string, { title: string; eyebrow: string; description: string }> = {
  "/": { title: "AI reliability, made visible.", eyebrow: "OVERVIEW", description: "A clear view of how your AI applications behave, where they fail, and what needs investigation." },
  "/projects": { title: "Projects", eyebrow: "WORKSPACE", description: "Connect and manage the AI applications you want to evaluate." },
  "/traces": { title: "Traces", eyebrow: "OBSERVABILITY", description: "Explore captured requests, model responses, retrieved context, and execution metadata." },
  "/evaluations": { title: "Evaluations", eyebrow: "QUALITY", description: "Review relevance, evidence support, contradictions, and evaluator performance." },
  "/findings": { title: "Findings", eyebrow: "INVESTIGATION", description: "Prioritise unsupported claims, irrelevant responses, and potential security signals." },
  "/settings": { title: "Settings", eyebrow: "CONFIGURATION", description: "Manage workspace preferences and integration configuration." }
};

export function ProductPage() {
  const { pathname } = useLocation();
  const page = pageContent[pathname] ?? pageContent["/"];
  const route = appRoutes.find((item) => item.path === pathname);
  return (
    <>
      <div className="page-heading">
        <div><p className="eyebrow">{page.eyebrow}</p><h1>{page.title}</h1><p className="page-description">{page.description}</p></div>
        <span className="workspace-badge">PERSONAL WORKSPACE</span>
      </div>
      {pathname === "/" ? (
        <div className="overview-grid">
          <section className="welcome-card">
            <div className="welcome-card__content"><p className="eyebrow">GET STARTED</p><h2>Bring your AI into focus.</h2><p>Start by creating a project and connecting an authorised AI application. VERITYOPS will give you a place to inspect traces and evaluate responses.</p><a className="text-link" href="/projects">Explore projects <span aria-hidden="true">→</span></a></div>
            <div className="orb" aria-hidden="true"><span>V</span></div>
          </section>
          <section className="metric-card"><p className="eyebrow">OBSERVABILITY</p><strong>—</strong><span>Traces captured</span><small>Connect a project to begin</small></section>
          <section className="metric-card"><p className="eyebrow">EVALUATION</p><strong>—</strong><span>Evaluations run</span><small>Awaiting first trace</small></section>
          <section className="metric-card"><p className="eyebrow">INVESTIGATION</p><strong>—</strong><span>Open findings</span><small>No findings yet</small></section>
          <section className="activity-card"><div><p className="eyebrow">RECENT ACTIVITY</p><h2>Nothing to review yet</h2></div><StatePanel title="Your workspace is ready" description="Once a project sends its first trace, recent activity and evaluation results will appear here." /></section>
          <section className="getting-started"><p className="eyebrow">NEXT STEPS</p><h2>Set up your workspace</h2><ol><li><span>01</span><div><strong>Create a project</strong><small>Give your AI application a home.</small></div></li><li><span>02</span><div><strong>Connect an integration</strong><small>Send approved traces through the SDK or API.</small></div></li><li><span>03</span><div><strong>Review your first finding</strong><small>Inspect evidence and evaluation signals.</small></div></li></ol></section>
        </div>
      ) : (
        <div className="page-placeholder"><StatePanel title={route ? `${route.label} is ready for your data` : "Page not found"} description={route ? "This section is part of the dashboard foundation. It will populate as the corresponding backend workflow is implemented." : "The page you requested does not exist."} /></div>
      )}
    </>
  );
}
