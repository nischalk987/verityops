import { describe, expect, it } from "vitest";
import { render, screen } from "@testing-library/react";
import { FormField } from "./FormField";

describe("FormField", () => {
  it("associates an accessible label and validation message", () => {
    render(<FormField id="project-name" label="Project name" error="Name is required" />);
    const input = screen.getByRole("textbox", { name: "Project name" });
    expect(input.getAttribute("aria-invalid")).toBe("true");
    expect(input.getAttribute("aria-describedby")).toBe("project-name-description");
    expect(screen.getByText("Name is required")).toBeTruthy();
  });
});
