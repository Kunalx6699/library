import { useEffect, useState } from "react";
import api from "../api/api";
import "./Reports.css";

function Reports() {
  const [type, setType] = useState("issued");
  const [data, setData] = useState([]);
  const [userId, setUserId] = useState("");
  const [error, setError] = useState("");

  const fetchReport = async () => {
    setError("");
    try {
      let url = `/reports/${type}`;
      if (type === "user" && userId) {
        url = `/reports/user/${userId}`;
      }
      const res = await api.get(url);
      setData(res.data);
    } catch {
      setError("Failed to load report");
      setData([]);
    }
  };

  useEffect(() => {
    if (type !== "user") fetchReport();
  }, [type]);

  return (
    <div className="reports-page">
      <h2>📊 Reports & History</h2>

      {/* Controls */}
      <div className="report-controls">
        <select value={type} onChange={(e) => setType(e.target.value)}>
          <option value="issued">Issued Books</option>
          <option value="returned">Returned Books</option>
          <option value="overdue">Overdue Books</option>
          <option value="user">User History</option>
        </select>

        {type === "user" && (
          <>
            <input
              type="number"
              placeholder="User ID"
              value={userId}
              onChange={(e) => setUserId(e.target.value)}
            />
            <button onClick={fetchReport}>Load</button>
          </>
        )}
      </div>

      {error && <p className="error">{error}</p>}

      {/* Table */}
      <div className="table-wrapper">
        <table>
          <thead>
            <tr>
              {data[0] &&
                Object.keys(data[0]).map((key) => (
                  <th key={key}>{key}</th>
                ))}
            </tr>
          </thead>
          <tbody>
            {data.map((row, idx) => (
              <tr key={idx}>
                {Object.values(row).map((val, i) => (
                  <td key={i}>{val ?? "—"}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default Reports;
