# Split v1

`split(cents, people)` receives a valid total in whole cents from 0 through 1,000,000 and an integer group size from 1 through 20. Return one whole, nonnegative share per person in input order. The shares must add up to the total and differ by at most one cent. Give leftover cents to the earliest people first. Keep people with a zero share.

The HTTP adapter validates these inputs. For `POST /v1/split` with a JSON object such as `{"cents":5,"people":3}`, return status 200 and JSON `{"sharesCents":[2,2,1]}`. Invalid amounts or group sizes, including missing fields, return 422 and `{"code":"INVALID_SPLIT"}`. Malformed JSON and other routes are outside this exercise.

The v1 client returns the complete array or throws an error with the provider's error code as its message. It must accept extra response fields. Each transport message in this exercise carries its JSON body as a string.

Run the existing tests from this folder with `node --test split.test.mjs`. The `before` directory holds the previous version of the calculation.
