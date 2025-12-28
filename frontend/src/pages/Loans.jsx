import { useEffect, useState } from "react";
import api, { issueBook, returnBook } from "../api/api";
import "./Loans.css";

const Loans = () => {
  const [users, setUsers] = useState([]);
  const [books, setBooks] = useState([]);

  const [issueData, setIssueData] = useState({
    user_id: "",
    book_id: ""
  });

  const [loanId, setLoanId] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  // ======================
  // Load Users & Books
  // ======================
  useEffect(() => {
    api.get("/users").then((res) => setUsers(res.data));
    api.get("/books?available=true").then((res) => setBooks(res.data));
  }, []);

  // ======================
  // Issue Book
  // ======================
  const handleIssue = async (e) => {
    e.preventDefault();
    setMessage("");
    setError("");

    try {
      const res = await issueBook(issueData);
      setMessage(res.data.message);
      setIssueData({ user_id: "", book_id: "" });
    } catch (err) {
      setError(err.response?.data?.error || "Issue failed");
    }
  };

  // ======================
  // Return Book
  // ======================
  const handleReturn = async (e) => {
    e.preventDefault();
    setMessage("");
    setError("");

    try {
      const res = await returnBook(loanId);
      setMessage(res.data.message);
      setLoanId("");
    } catch (err) {
      setError(err.response?.data?.error || "Return failed");
    }
  };

  return (
    <div className="loans-container">
      <h2>📚 Issue & Return Books</h2>

      <div className="cards">

        {/* Issue Book */}
        <div className="card">
          <h3>Issue Book</h3>
          <form onSubmit={handleIssue}>

            <label>User</label>
            <select
              value={issueData.user_id}
              onChange={(e) =>
                setIssueData({ ...issueData, user_id: e.target.value })
              }
              required
            >
              <option value="">Select User</option>
              {users.map((u) => (
                <option key={u.id} value={u.id}>
                  {u.name} ({u.role})
                </option>
              ))}
            </select>

            <label>Book</label>
            <select
              value={issueData.book_id}
              onChange={(e) =>
                setIssueData({ ...issueData, book_id: e.target.value })
              }
              required
            >
              <option value="">Select Book</option>
              {books.map((b) => (
                <option key={b.id} value={b.id}>
                  {b.title} — {b.author}
                </option>
              ))}
            </select>

            <button type="submit">Issue Book</button>
          </form>
        </div>

        {/* Return Book */}
        <div className="card">
          <h3>Return Book</h3>
          <form onSubmit={handleReturn}>
            <label>Loan ID</label>
            <input
              type="number"
              value={loanId}
              onChange={(e) => setLoanId(e.target.value)}
              required
            />

            <button className="secondary" type="submit">
              Return Book
            </button>
          </form>
        </div>

      </div>

      {message && <p className="success">{message}</p>}
      {error && <p className="error">{error}</p>}
    </div>
  );
};

export default Loans;
