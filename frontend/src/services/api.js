const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || ""

const api = axios.create({
  baseURL: API_BASE_URL,
})
import axios from "axios"


api.interceptors.request.use((config) => {
  const accessToken = localStorage.getItem("access_token")

  if (accessToken) {
    config.headers.Authorization = `Bearer ${accessToken}`
  }

  return config
})

api.interceptors.response.use(
  (response) => response,

  async (error) => {
    const originalRequest = error.config
    const refreshToken = localStorage.getItem("refresh_token")

    if (
      error.response?.status === 401 &&
      refreshToken &&
      originalRequest &&
      !originalRequest._retry
    ) {
      originalRequest._retry = true

      try {
        const response = await axios.post(
          `${API_BASE_URL}/users/api/token/refresh/`,
          {
            refresh: refreshToken,
          }
        )

        const newAccessToken = response.data.access
        localStorage.setItem("access_token", newAccessToken)

        originalRequest.headers.Authorization = `Bearer ${newAccessToken}`

        return api(originalRequest)
      } catch {
        localStorage.removeItem("access_token")
        localStorage.removeItem("refresh_token")
        window.location.href = "/auth/login"
      }
    }

    return Promise.reject(error)
  }
)

export default api
