import { useEffect, useState } from "react";
import { getDashboardStats } from "../api/api";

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
      } catch (err) {
        setError("Failed to load dashboard data");
      }
    };

    loadStats();
  }, []);

  return (
    <div>
      <h2>Dashboard</h2>

      {error && (
        <p style={{ color: "red" }}>{error}</p>
      )}

      <div style={{ display: "flex", gap: "20px", marginTop: "20px" }}>
        <DashboardCard title="Total Books" value={stats.total_books} />
        <DashboardCard title="Books Issued" value={stats.issued_books} />
        <DashboardCard title="Books Available" value={stats.available_books} />
        <DashboardCard title="Registered Users" value={stats.total_users} />
        <DashboardCard title="Overdue Books" value={stats.overdue_books} />
      </div>
    </div>
  );
}

function DashboardCard({ title, value }) {
  return (
    <div
      style={{
        border: "1px solid #ccc",
        padding: "15px",
        minWidth: "160px",
        textAlign: "center"
      }}
    >
      <h4>{title}</h4>
      <p style={{ fontSize: "22px", fontWeight: "bold" }}>{value}</p>
    </div>
  );
}

export default Dashboard;
