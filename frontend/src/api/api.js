import axios from "axios";

// ==============================
// Axios Instance
// ==============================

const api = axios.create({
  baseURL: "http://127.0.0.1:5000/api",
  headers: {
    "Content-Type": "application/json"
  }
});

// ==============================
// Attach JWT Token Automatically
// ==============================

api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});


// ==============================
// Auth APIs
// ==============================

export const login = (data) =>
  api.post("/auth/login", data);

export const register = (data) =>
  api.post("/auth/register", data);


// ==============================
// Dashboard APIs
// ==============================

export const getDashboardStats = () =>
  api.get("/dashboard");


// ==============================
// Book APIs
// ==============================

export const getBooks = (params = "") =>
  api.get(`/books${params}`);

export const addBook = (data) =>
  api.post("/books", data);

export const updateBook = (id, data) =>
  api.put(`/books/${id}`, data);

export const deleteBook = (id) =>
  api.delete(`/books/${id}`);


// ==============================
// Loan APIs
// ==============================

export const issueBook = (data) =>
  api.post("/loans/issue", data);

export const returnBook = (loanId) =>
  api.post(`/loans/return/${loanId}`);


// ==============================
// Fine APIs
// ==============================

export const getFines = () =>
  api.get("/fines");

export const payFine = (fineId) =>
  api.post(`/fines/pay/${fineId}`);


// ==============================
// Request / Reservation APIs
// ==============================

export const requestBook = (data) =>
  api.post("/requests", data);

export const getRequests = () =>
  api.get("/requests");


export default api;
