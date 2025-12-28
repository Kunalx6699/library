function Fines() {
  return (
    <div className="page">
      <h2>💰 Fines</h2>

      <div className="card" style={{ marginTop: "20px" }}>
        <p style={{ color: "var(--muted)", marginBottom: "10px" }}>
          Fine management module
        </p>

        <ul style={{ color: "var(--text)", lineHeight: "1.8" }}>
          <li>• View all issued fines</li>
          <li>• Check overdue loan penalties</li>
          <li>• Mark fines as paid</li>
          <li>• Fine calculation based on return date</li>
        </ul>

        <p style={{ marginTop: "15px", color: "var(--muted)" }}>
          (This section will be activated once fines are generated.)
        </p>
      </div>
    </div>
  );
}

export default Fines;
