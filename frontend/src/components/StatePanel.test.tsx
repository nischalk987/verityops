import { describe, expect, it } from "vitest";
import { render, screen } from "@testing-library/react";
import { StatePanel } from "./StatePanel";

describe("StatePanel", () => {
  it("exposes error messages as alerts", () => {
    render(<StatePanel kind="error" title="Something failed" description="Try again later." />);
    expect(screen.getByRole("alert")).toBeTruthy();
  });

  it("renders an empty state for an empty workspace", () => {
    render(<StatePanel title="Nothing here" description="Add a project to get started." />);
    expect(screen.getByRole("status").textContent).toContain("Nothing here");
  });
});
