# ---------- Build stage ----------
FROM node:22 AS build

# Accept build-time variables
ARG VITE_API_BASE
ARG VITE_ORDER_API
ARG VITE_USER_API

# Set working directory
WORKDIR /app

# Copy package files and install dependencies
COPY package*.json ./
RUN npm install

# Copy the rest of the source code and build the app
COPY . .
RUN npm run build

# ---------- Production stage ----------
FROM nginx:alpine

# Copy build files to Nginx html directory
COPY --from=build /app/dist /usr/share/nginx/html

# Expose the port React will be served on
EXPOSE 80

# Start Nginx
CMD ["nginx", "-g", "daemon off;"]
