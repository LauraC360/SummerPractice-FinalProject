import React, { useEffect, useState } from "react";
import {
  Container,
  Grid,
  Card,
  CardContent,
  Typography,
  Button,
  CardMedia,
} from "@mui/material";
import { Link } from "react-router-dom";

const Products = () => {
  const [products, setProducts] = useState([]);
  const API_BASE = import.meta.env.VITE_API_BASE;

  useEffect(() => {
    fetch(`${API_BASE}/products`)
      .then((res) => res.json())
      .then((data) => setProducts(data))
      .catch((err) => console.error("Error loading products:", err));
  }, [API_BASE]);

  return (
    <Container sx={{ marginTop: 4 }}>
      <Typography variant="h4" gutterBottom color="purple">
        Products
      </Typography>
      <Grid container spacing={4}>
        {products.map((p) => (
          <Grid item xs={12} sm={6} md={4} key={p.id}>
            <Card
              sx={{
                height: "100%",
                display: "flex",
                flexDirection: "column",
                backgroundColor: "#1a1a1a",
                color: "white",
              }}
            >
              {p.image_url && (
                <CardMedia
                  component="img"
                  height="300"
                  image={p.image_url}
                  alt={p.name}
                />
              )}
              <CardContent sx={{ flexGrow: 1 }}>
                <Typography variant="h6" gutterBottom>
                  {p.name}
                </Typography>
                <Typography variant="body2" sx={{ marginBottom: 1 }}>
                  {p.description}
                </Typography>
                <Typography variant="subtitle1" sx={{ fontWeight: "bold" }}>
                  ${p.price}
                </Typography>
              </CardContent>
              <Button
                component={Link}
                to={`/products/${p.id}`}
                variant="contained"
                sx={{ backgroundColor: "purple", margin: 1 }}
              >
                Details
              </Button>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default Products;
