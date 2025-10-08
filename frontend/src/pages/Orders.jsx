// src/pages/Orders.js
import React, { useEffect, useState } from "react";
import { Container, Typography, Card, CardContent, Grid } from "@mui/material";

const Orders = () => {
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    fetch("http://localhost:5002/orders") // include JWT auth if backend requires
      .then(res => res.json())
      .then(data => setOrders(data))
      .catch(err => console.error(err));
  }, []);

  return (
    <Container>
      <Typography variant="h4" gutterBottom>Orders</Typography>
      <Grid container spacing={2}>
        {orders.map(o => (
          <Grid item xs={12} sm={6} md={4} key={o.id}>
            <Card>
              <CardContent>
                <Typography variant="subtitle1">Order ID: {o.id}</Typography>
                <Typography variant="body2">Total: ${o.total}</Typography>
                <Typography variant="body2">Items:</Typography>
                <ul>
                  {o.items.map((i, idx) => (
                    <li key={idx}>{i.product_id} x {i.qty}</li>
                  ))}
                </ul>
                <Typography variant="caption">Created: {new Date(o.created_at).toLocaleString()}</Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default Orders;