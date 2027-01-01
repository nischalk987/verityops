import { NavLink, Outlet } from "react-router-dom";
import { appRoutes } from "../types/navigation";

export function AppLayout() {
  return (
    <div className="app-shell">
      <a className="skip-link" href="#main-content">Skip to content</a>
      <aside className="sidebar" aria-label="Main navigation">
        <div className="brand-lockup">
          <span className="brand-mark" aria-hidden="true">V</span>
          <span><strong>VERITYOPS</strong><small>AI RELIABILITY PLATFORM</small></span>
        </div>
        <div className="workspace-switcher">
          <span className="workspace-dot" aria-hidden="true" />
          <span><small>WORKSPACE</small><strong>Personal workspace</strong></span>
          <span aria-hidden="true">⌄</span>
        </div>
        <nav className="primary-nav" aria-label="Main navigation">
          <p className="nav-heading">WORKSPACE</p>
          {appRoutes.map((route) => (
            <NavLink key={route.path} to={route.path} end={route.path === "/"} className={({ isActive }) => isActive ? "nav-link nav-link--active" : "nav-link"}>
              <span className="nav-link__indicator" aria-hidden="true" />
              {route.label}
            </NavLink>
          ))}
        </nav>
        <div className="sidebar-footer"><span className="status-dot" /> API connection not configured</div>
      </aside>
      <div className="app-main">
        <header className="topbar">
          <div><span className="topbar-label">ENVIRONMENT</span><span className="environment-pill">Development</span></div>
          <div className="topbar-user"><span className="avatar">N</span><span>Workspace owner</span></div>
        </header>
        <main id="main-content" className="page-content" tabIndex={-1}>
          <Outlet />
        </main>
      </div>
    </div>
  );
}
