import { BrowserRouter } from "react-router-dom";
import { AppRouter } from "./routes/AppRouter";
import "./styles/tokens.css";
import "./styles/app.css";

export default function App() {
  return <BrowserRouter><AppRouter /></BrowserRouter>;
}
