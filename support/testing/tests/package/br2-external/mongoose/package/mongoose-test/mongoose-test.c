#include <stdlib.h>

#include <mongoose.h>

/*
 * GET /api/sum?a=X&b=Y and POST /api/sum with {"a":X,"b":Y} reply
 * {"sum":X+Y}, other URIs are served from the directory given as
 * argument.
 */
static void handler(struct mg_connection *c, int ev, void *ev_data)
{
	struct mg_http_message *hm = ev_data;
	const char *root = c->fn_data;
	long a, b;

	if (ev != MG_EV_HTTP_MSG)
		return;

	if (mg_match(hm->uri, mg_str("/api/sum"), NULL)) {
		if (mg_strcmp(hm->method, mg_str("POST")) == 0) {
			a = mg_json_get_long(hm->body, "$.a", 0);
			b = mg_json_get_long(hm->body, "$.b", 0);
		} else {
			char buf[32];

			mg_http_get_var(&hm->query, "a", buf, sizeof(buf));
			a = strtol(buf, NULL, 10);
			mg_http_get_var(&hm->query, "b", buf, sizeof(buf));
			b = strtol(buf, NULL, 10);
		}
		mg_http_reply(c, 200, "Content-Type: application/json\r\n",
			      "{%m:%ld}\n", MG_ESC("sum"), a + b);
	} else {
		struct mg_http_serve_opts opts = { .root_dir = root };

		mg_http_serve_dir(c, hm, &opts);
	}
}

int main(int argc, char *argv[])
{
	struct mg_mgr mgr;

	if (argc != 3)
		return 1;

	mg_log_set(MG_LL_ERROR);
	mg_mgr_init(&mgr);
	if (mg_http_listen(&mgr, argv[1], handler, argv[2]) == NULL)
		return 1;
	for (;;)
		mg_mgr_poll(&mgr, 1000);

	return 0;
}
