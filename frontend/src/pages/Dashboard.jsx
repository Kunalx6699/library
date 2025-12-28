import { useEffect, useState } from "react";
import { getDashboardStats } from "../api/api";
import "./Dashboard.css";

function Dashboard() {
  const [stats, setStats] = useState({
    total_books: 0,
    issued_books: 0,
    available_books: 0,
    total_users: 0,
    overdue_books: 0
  });

  const [error, setError] = useState("");

  useEffect(() => {
    const loadStats = async () => {
      try {
        const res = await getDashboardStats();
        setStats(res.data);
      } catch {
        setError("Failed to load dashboard data");
      }
    };
    loadStats();
  }, []);

  return (
    <div className="dashboard-page">
      <h2>📊 Dashboard</h2>

      {error && <p className="error">{error}</p>}

      <div className="stats-grid">
        <DashboardCard title="Total Books" value={stats.total_books} />
        <DashboardCard title="Books Issued" value={stats.issued_books} />
        <DashboardCard title="Books Available" value={stats.available_books} />
        <DashboardCard title="Registered Users" value={stats.total_users} />
        <DashboardCard title="Overdue Books" value={stats.overdue_books} danger />
      </div>
    </div>
  );
}

function DashboardCard({ title, value, danger }) {
  return (
    <div className={`stat-card ${danger ? "danger" : ""}`}>
      <p className="stat-title">{title}</p>
      <p className="stat-value">{value}</p>
    </div>
  );
}

export default Dashboard;
