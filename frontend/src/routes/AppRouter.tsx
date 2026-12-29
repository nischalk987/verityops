import { Navigate, Route, Routes } from "react-router-dom";
import { AppLayout } from "../layouts/AppLayout";
import { ProductPage } from "../pages/Pages";
import { StatePanel } from "../components/StatePanel";

function AccessDenied() {
  return <StatePanel kind="denied" title="Access restricted" description="You do not have permission to view this workspace. Ask a workspace administrator for access." />;
}

function NotFound() {
  return <StatePanel kind="error" title="Page not found" description="The page may have moved or the address may be incorrect." />;
}

export function AppRouter() {
  return (
    <Routes>
      <Route element={<AppLayout />}>
        <Route index element={<ProductPage />} />
        <Route path="projects" element={<ProductPage />} />
        <Route path="traces" element={<ProductPage />} />
        <Route path="evaluations" element={<ProductPage />} />
        <Route path="findings" element={<ProductPage />} />
        <Route path="settings" element={<ProductPage />} />
        <Route path="access-denied" element={<AccessDenied />} />
        <Route path="not-found" element={<NotFound />} />
        <Route path="*" element={<Navigate to="/not-found" replace />} />
      </Route>
    </Routes>
  );
}
