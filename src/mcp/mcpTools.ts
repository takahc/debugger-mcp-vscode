import { DebugSessionTracker } from '../variable/debugSessionTracker';

export const tools = {
    get_variables: (req: any, res: any) => {
        const sessionTracker = DebugSessionTracker.currentTracker;
        if (!sessionTracker) {
            return { error: "No active debug session tracker." };
        }

        const imageVariables = sessionTracker.gatherImageVariables();
        const values: any = [];
        imageVariables.forEach((variable: any) => {
            values.push(variable.getVariableValuesAsDict());
        });

        return { variables: values };
    }
};