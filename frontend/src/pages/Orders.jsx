import React, { useEffect, useState } from "react";
import { Container, Typography, Card, CardContent, Grid } from "@mui/material";

const Orders = () => {
  const [orders, setOrders] = useState([]);
  const ORDER_API = import.meta.env.VITE_ORDER_API;

  useEffect(() => {
    fetch(`${ORDER_API}/orders`)
      .then((res) => res.json())
      .then((data) => setOrders(data))
      .catch((err) => console.error("Error loading orders:", err));
  }, [ORDER_API]);

  return (
    <Container>
      <Typography variant="h4" gutterBottom>
        Orders
      </Typography>
      <Grid container spacing={2}>
        {orders.map((o) => (
          <Grid item xs={12} sm={6} md={4} key={o.id}>
            <Card>
              <CardContent>
                <Typography variant="subtitle1">Order ID: {o.id}</Typography>
                <Typography variant="body2">Total: ${o.total}</Typography>
                <Typography variant="body2">Items:</Typography>
                <ul>
                  {o.items.map((i, idx) => (
                    <li key={idx}>
                      Product {i.product_id} × {i.qty}
                    </li>
                  ))}
                </ul>
                <Typography variant="caption">
                  Created: {new Date(o.created_at).toLocaleString()}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default Orders;
