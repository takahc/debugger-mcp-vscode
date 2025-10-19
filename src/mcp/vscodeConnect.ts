const express = require('express');
import { tools } from './mcpTools';

export class VSCodeConnector {
    static app: any = null;
    static server: any = null;
    host: string;
    port: number;

    constructor(host: string, port: number) {
        if (!VSCodeConnector.app) {
            VSCodeConnector.app = express();
        }
        this.host = host;
        this.port = port;
        this._buildApi();
    }

    _buildApi() {
        VSCodeConnector.app.get('/health', (req: any, res: any) => {
            res.send({ status: 'running' });
        });

        VSCodeConnector.app.get("/get_variables", (req: any, res: any) => {
            const ret = tools.get_variables(req, res);
            return res.send(ret);
        });
    }

    start(forceRestart: boolean = false) {
        if (VSCodeConnector.server) {
            if (!forceRestart) {
                console.log('VSCode Connector is already running.');
                return;
            }
            else {
                console.log('Restarting VSCode Connector...');
                this.stop();
            }
        }

        // Start the Express server
        console.log("Starting VSCode Connector...");
        VSCodeConnector.server = VSCodeConnector.app.listen(this.port, this.host, () => {
            console.log(`VSCode Connector listening at http://${this.host}:${this.port}`);
        });
    }

    stop() {
        if (VSCodeConnector.server) {
            console.log("Stopping VSCode Connector...");
            VSCodeConnector.server.close(() => {
                console.log('VSCode Connector stopped.');
            });
        }
        else {
            console.log('VSCode Connector is not running.');
        }
    }
}

