import type { ReactNode } from "react";

type StatePanelProps = {
  title: string;
  description: string;
  kind?: "empty" | "loading" | "error" | "denied";
  action?: ReactNode;
};

export function StatePanel({ title, description, kind = "empty", action }: StatePanelProps) {
  return (
    <section className={`state-panel state-panel--${kind}`} role={kind === "error" ? "alert" : "status"}>
      <span className="state-panel__eyebrow">{kind.replace("-", " ")}</span>
      <h2>{title}</h2>
      <p>{description}</p>
      {action ? <div className="state-panel__action">{action}</div> : null}
    </section>
  );
}
