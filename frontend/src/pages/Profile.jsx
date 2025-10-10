import React, { useEffect, useState } from "react";
import { Container, Typography } from "@mui/material";

const Profile = () => {
  const [user, setUser] = useState(null);
  const USER_API = import.meta.env.VITE_USER_API;

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) return;
    fetch(`${USER_API}/me`, {
      headers: { Authorization: `Bearer ${token}` },
    })
      .then((res) => res.json())
      .then((data) => setUser(data))
      .catch((err) => console.error("Profile load error:", err));
  }, [USER_API]);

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
