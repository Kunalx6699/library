import { BrowserRouter as Router, Routes, Route, Navigate, Link } from "react-router-dom";
import { useState } from "react";

import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import Books from "./pages/Books";
import Loans from "./pages/Loans";
import Fines from "./pages/Fines";
import Reports from "./pages/Reports";
import Profile from "./pages/Profile";

import "./App.css";

function App() {
  const [token, setToken] = useState(localStorage.getItem("token"));

  const handleLogout = () => {
    localStorage.removeItem("token");
    setToken(null);
  };

  if (!token) {
    return (
      <Router>
        <Routes>
          <Route path="*" element={<Login setToken={setToken} />} />
        </Routes>
      </Router>
    );
  }

  return (
    <Router>
      <div className="app-layout">
        {/* Sidebar */}
        <aside className="sidebar">
          <h2 className="logo">📚 Library</h2>

          <nav className="nav-links">
            <Link to="/dashboard">Dashboard</Link>
            <Link to="/books">Books</Link>
            <Link to="/loans">Issue / Return</Link>
            <Link to="/fines">Fines</Link>
            <Link to="/reports">Reports</Link>
            <Link to="/profile">Profile</Link>
          </nav>

          <button className="logout-btn" onClick={handleLogout}>
            Logout
          </button>
        </aside>

        {/* Main Content */}
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Navigate to="/dashboard" />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/books" element={<Books />} />
            <Route path="/loans" element={<Loans />} />
            <Route path="/fines" element={<Fines />} />
            <Route path="/reports" element={<Reports />} />
            <Route path="/profile" element={<Profile />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
