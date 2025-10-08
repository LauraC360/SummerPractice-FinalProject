// src/pages/Home.js
import React from "react";
import { Typography, Container, Button } from "@mui/material";
import { Link } from "react-router-dom";

const Home = () => {
  return (
    <Container>
      <Typography variant="h3" gutterBottom>Welcome to EcomApp</Typography>
      <Typography variant="body1" paragraph>
        Browse products, create orders, and manage your profile.
      </Typography>
      <Button component={Link} to="/products" variant="contained" color="primary">
        View Products
      </Button>
    </Container>
  );
};

export default Home;