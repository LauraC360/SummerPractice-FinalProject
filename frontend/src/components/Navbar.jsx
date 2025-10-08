import React from "react";
import { AppBar, Toolbar, Typography, Button } from "@mui/material";
import { Link, useNavigate } from "react-router-dom";

const Navbar = () => {
  const navigate = useNavigate();
  const token = localStorage.getItem("token");

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <AppBar position="static">
      <Toolbar>
        <Typography variant="h6" sx={{ flexGrow: 1 }}>
          EcomApp
        </Typography>
        <Button color="inherit" component={Link} to="/">Home</Button>
        <Button color="inherit" component={Link} to="/products">Products</Button>
        {token && <Button color="inherit" component={Link} to="/orders">Cart</Button>}
        {token && <Button color="inherit" component={Link} to="/profile">Profile</Button>}
        {!token && <Button color="inherit" component={Link} to="/signup">Signup</Button>}
        {!token && <Button color="inherit" component={Link} to="/login">Login</Button>}
        {token && <Button color="inherit" onClick={handleLogout}>Logout</Button>}
      </Toolbar>
    </AppBar>
  );
};

export default Navbar;