import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import {
  Container,
  Typography,
  Button,
  TextField,
  Box,
  Card,
  CardMedia,
} from "@mui/material";

const ProductDetails = () => {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [qty, setQty] = useState(1);

  const PRODUCT_API = import.meta.env.VITE_API_BASE;
  const ORDER_API = import.meta.env.VITE_ORDER_API;

  useEffect(() => {
    fetch(`${PRODUCT_API}/products/${id}`)
      .then((res) => res.json())
      .then((data) => setProduct(data))
      .catch((err) => console.error("Error fetching product:", err));
  }, [id, PRODUCT_API]);

  const handleAddToCart = () => {
    const token = localStorage.getItem("token");
    if (!token) {
      alert("Login required");
      return;
    }

    fetch(`${ORDER_API}/orders`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        user_email: "demo@example.com",
        items: [{ product_id: product.id, qty }],
      }),
    })
      .then((res) => res.json())
      .then((data) => alert(`Order created with ID ${data.id}`))
      .catch((err) => console.error("Error creating order:", err));
  };

  if (!product) return <Container>Loading...</Container>;

  return (
    <Container sx={{ marginTop: 4 }}>
      <Box sx={{ display: "flex", gap: 4, flexWrap: "wrap" }}>
        <Card sx={{ maxWidth: 400 }}>
          {product.image_url && (
            <CardMedia
              component="img"
              height="300"
              image={product.image_url}
              alt={product.name}
            />
          )}
        </Card>

        <Box sx={{ flex: 1, minWidth: 250 }}>
          <Typography variant="h4" gutterBottom color="purple">
            {product.name}
          </Typography>
          <Typography variant="body1" paragraph>
            {product.description}
          </Typography>
          <Typography variant="h5" sx={{ fontWeight: "bold" }}>
            ${product.price}
          </Typography>
          <TextField
            type="number"
            label="Quantity"
            value={qty}
            onChange={(e) => setQty(Number(e.target.value))}
            inputProps={{ min: 1 }}
            margin="normal"
            sx={{ width: 100 }}
          />
          <Button
            variant="contained"
            color="primary"
            sx={{ backgroundColor: "purple", display: "block", marginTop: 2 }}
            onClick={handleAddToCart}
          >
            Add to Cart
          </Button>
        </Box>
      </Box>
    </Container>
  );
};

export default ProductDetails;
