import api from "./api";

export const runRanking = async () => {

    const response = await api.post("/rank");

    return response.data;

};

export const getSummary = async () => {

    const response = await api.get("/summary");

    return response.data;

};

export const downloadCSV = () => {

    window.open(
        "http://127.0.0.1:8000/download/submission",
        "_blank"
    );

};

export const downloadReport = () => {

    window.open(
        "http://127.0.0.1:8000/download/report",
        "_blank"
    );

};

export const getHealth = async () => {
    const response = await api.get("/health");
    return response.data;
};

export const getDataset = async () => {
    const response = await api.get("/dataset");
    return response.data;
};