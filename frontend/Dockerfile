FROM node:22-slim AS build

WORKDIR /app

COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund

COPY . .

# The storefront talks to the API at this base URL (build-time public env).
ARG NUXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1
ENV NUXT_PUBLIC_API_BASE_URL=$NUXT_PUBLIC_API_BASE_URL

RUN npm run build

FROM node:22-slim

WORKDIR /app
ENV NODE_ENV=production \
    NUXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1 \
    PORT=3000

COPY --from=build /app/.output ./.output

EXPOSE 3000
CMD ["node", ".output/server/index.mjs"]
