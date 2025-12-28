import { useEffect, useState } from "react";
import api from "../api/api";
import "./Profile.css";

function Profile() {
  const [profile, setProfile] = useState({
    name: "",
    email: "",
    role: "",
    borrow_limit: 0,
    active: true
  });

  const [passwordForm, setPasswordForm] = useState({
    current_password: "",
    new_password: ""
  });

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const loadProfile = async () => {
    try {
      const res = await api.get("/profile");
      setProfile(res.data);
    } catch {
      setError("Failed to load profile");
    }
  };

  useEffect(() => {
    loadProfile();
  }, []);

  const handleProfileChange = (e) => {
    setProfile({ ...profile, [e.target.name]: e.target.value });
  };

  const handlePasswordChange = (e) => {
    setPasswordForm({ ...passwordForm, [e.target.name]: e.target.value });
  };

  const updateProfile = async () => {
    setError("");
    setMessage("");
    try {
      await api.put("/profile", {
        name: profile.name,
        email: profile.email
      });
      setMessage("Profile updated successfully");
    } catch {
      setError("Failed to update profile");
    }
  };

  const updatePassword = async () => {
    setError("");
    setMessage("");
    try {
      await api.put("/profile/password", passwordForm);
      setMessage("Password updated successfully");
      setPasswordForm({ current_password: "", new_password: "" });
    } catch {
      setError("Password update failed");
    }
  };

  return (
    <div className="profile-page">
      <h2>👤 User Profile</h2>

      {error && <p className="error">{error}</p>}
      {message && <p className="success">{message}</p>}

      {/* Profile Card */}
      <div className="profile-card">
        <h3>Profile Information</h3>

        <label>Name</label>
        <input
          name="name"
          value={profile.name}
          onChange={handleProfileChange}
        />

        <label>Email</label>
        <input
          name="email"
          value={profile.email}
          onChange={handleProfileChange}
        />

        <label>Role</label>
        <input value={profile.role} disabled />

        <button onClick={updateProfile}>Update Profile</button>
      </div>

      {/* Password Card */}
      <div className="profile-card">
        <h3>Change Password</h3>

        <label>Current Password</label>
        <input
          type="password"
          name="current_password"
          value={passwordForm.current_password}
          onChange={handlePasswordChange}
        />

        <label>New Password</label>
        <input
          type="password"
          name="new_password"
          value={passwordForm.new_password}
          onChange={handlePasswordChange}
        />

        <button className="secondary" onClick={updatePassword}>
          Change Password
        </button>
      </div>
    </div>
  );
}

export default Profile;
