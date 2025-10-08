// src/pages/Profile.js
import React, { useEffect, useState } from "react";
import { Container, Typography } from "@mui/material";

const Profile = () => {
  const [user, setUser] = useState(null);

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) return;
    fetch("http://localhost:5003/me", {
      headers: { Authorization: `Bearer ${token}` },
    })
      .then(res => res.json())
      .then(data => setUser(data))
      .catch(err => console.error(err));
  }, []);

  if (!user) return <Container>Loading...</Container>;

  return (
    <Container>
      <Typography variant="h4">Profile</Typography>
      <Typography variant="body1">ID: {user.id}</Typography>
      <Typography variant="body1">Email: {user.email}</Typography>
    </Container>
  );
};

export default Profile;