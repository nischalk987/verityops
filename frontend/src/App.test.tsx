import { describe, expect, it } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import App from "./App";

describe("VERITYOPS dashboard shell", () => {
  it("renders the product name and accessible primary navigation", () => {
    render(<App />);
    expect(screen.getByRole("link", { name: /skip to content/i })).toBeTruthy();
    expect(screen.getByRole("navigation", { name: /main navigation/i })).toBeTruthy();
    expect(screen.getByRole("heading", { name: /ai reliability, made visible/i })).toBeTruthy();
  });

  it("navigates between product sections", () => {
    render(<App />);
    fireEvent.click(screen.getByRole("link", { name: "Traces" }));
    expect(screen.getByRole("heading", { name: "Traces" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Traces" }).getAttribute("aria-current")).toBe("page");
  });

  it("provides an explicit access denied route", () => {
    window.history.pushState({}, "", "/access-denied");
    render(<App />);
    expect(screen.getByRole("heading", { name: "Access restricted" })).toBeTruthy();
  });
});
