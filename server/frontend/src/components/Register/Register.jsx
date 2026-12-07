
import React, { useState } from "react";
import "./Register.css";

const Register = () => {
  const [formData, setFormData] = useState({
    username: "",
    firstName: "",
    lastName: "",
    email: "",
    password: ""
  });

  const handleChange = (event) => {
    setFormData({
      ...formData,
      [event.target.name]: event.target.value
    });
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    try {
      const response = await fetch(
        window.location.origin + "/djangoapp/register",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(formData)
        }
      );

      const result = await response.json();

      if (response.ok) {
        alert("Registration successful! Please log in.");
        window.location.href = "/login";
      } else {
        alert(result.error || "Registration failed.");
      }
    } catch (error) {
      alert("Cannot connect to server.");
    }
  };

  return (
    <div className="register-container">
      <h2>Sign Up</h2>

      <form onSubmit={handleSubmit}>
        <label>Username</label>
        <input type="text" name="username" value={formData.username}
          onChange={handleChange} required />

        <label>First Name</label>
        <input type="text" name="firstName" value={formData.firstName}
          onChange={handleChange} required />

        <label>Last Name</label>
        <input type="text" name="lastName" value={formData.lastName}
          onChange={handleChange} required />

        <label>Email</label>
        <input type="email" name="email" value={formData.email}
          onChange={handleChange} required />

        <label>Password</label>
        <input type="password" name="password" value={formData.password}
          onChange={handleChange} required />

        <button type="submit">Register</button>
      </form>
    </div>
  );
};

export default Register;
