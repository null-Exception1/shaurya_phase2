import express from "express";

const FLAG = process.env.FLAG ?? "FLAG=nite{did_you_make_an_unauthorized_request?}";

express()
  // http://secret:1337/flag
  .get("/flag", (req, res) => res.send(FLAG))
  .listen(1337);
