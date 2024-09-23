import { toast } from "react-toastify";

const ToastManager = {
  success: (message) => {
    toast.success(message, {
      hideProgressBar: true,
      position: "top-center",
      theme: "colored",
      autoClose: 3000,
    });
  },

  error: (message) => {
    toast.error(message, {
      hideProgressBar: true,
      position: "top-center",
      theme: "colored",
      autoClose: 3000,
    });
  },
  info: (message) => {
    toast.info(message, {
      hideProgressBar: true,
      position: "top-center",
      theme: "colored",
      autoClose: 3000,
    });
  },

  warning: (message) => {
    toast.warning(message, {
      hideProgressBar: true,
      position: "top-center",
      theme: "colored",
      autoClose: 3000,
    });
  },
};
export { ToastManager };
