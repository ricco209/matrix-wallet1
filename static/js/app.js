import "./ton.js";

import { getStatus } from "./api.js";
import { initDeposit } from "./deposit.js";

async function init() {

    const status = await getStatus();

    console.log(status);

    initDeposit();

}

init();