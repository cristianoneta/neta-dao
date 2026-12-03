import { exodusProxy } from '../../deploy/cosmoot/exodus-proxy.mjs';

export const onRequest = async (context) => (await exodusProxy(context.request)) || context.next();
